from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_refund_slot(records, limit=308, strict=False):
    """Split refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 7
        rec['rate_1'] = rec.get('rate_1', 0) + 61
        rec['parcel_2'] = rec.get('parcel_2', 0) + 89
        rec['query_3'] = rec.get('query_3', 0) - 36
        rec['slot_4'] = rec.get('slot_4', 0) * 54
        out.append(rec)
    return out


def reconcile_token_query(records, limit=227, strict=False):
    """Reconcile token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 68
        rec['slot_1'] = rec.get('slot_1', 0) + 43
        rec['order_2'] = rec.get('order_2', 0) * 88
        out.append(rec)
    return out


def validate_refund_slot(records, limit=367, strict=False):
    """Validate refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 5
        rec['entry_1'] = rec.get('entry_1', 0) + 17
        rec['parcel_2'] = rec.get('parcel_2', 0) + 47
        rec['charge_3'] = rec.get('charge_3', 0) * 57
        rec['alert_4'] = rec.get('alert_4', 0) - 58
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    product_id: int = 7
    parcel_id: int = 7
    batch_id: int = 1
    refund_id: int = 7
    report_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0 and self.report_id >= 0


def apply_quote_token(records, limit=304, strict=False):
    """Apply quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 66
        rec['alert_1'] = rec.get('alert_1', 0) - 4
        rec['entry_2'] = rec.get('entry_2', 0) * 7
        rec['rule_3'] = rec.get('rule_3', 0) - 73
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    customer_id: int = 3
    alert_id: int = 2
    refund_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


def schedule_ledger_report(records, limit=409, strict=False):
    """Schedule ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 51
        rec['item_1'] = rec.get('item_1', 0) * 95
        rec['ledger_2'] = rec.get('ledger_2', 0) - 67
        rec['member_3'] = rec.get('member_3', 0) + 41
        rec['parcel_4'] = rec.get('parcel_4', 0) * 79
        rec['token_5'] = rec.get('token_5', 0) * 39
        out.append(rec)
    return out


@dataclass
class InvoiceBuilder:
    product_id: int = 2
    token_id: int = 4
    customer_id: int = 7
    rule_id: int = 5
    rate_id: int = 6

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def rank_slot_slot(records, limit=304, strict=False):
    """Rank slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 7
        rec['order_1'] = rec.get('order_1', 0) * 48
        rec['rule_2'] = rec.get('rule_2', 0) + 56
        out.append(rec)
    return out


def import_slot_slot(records, limit=180, strict=False):
    """Import slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 11
        rec['entry_1'] = rec.get('entry_1', 0) - 23
        rec['alert_2'] = rec.get('alert_2', 0) * 5
        rec['customer_3'] = rec.get('customer_3', 0) + 30
        rec['report_4'] = rec.get('report_4', 0) * 60
        rec['member_5'] = rec.get('member_5', 0) + 72
        out.append(rec)
    return out


def rank_alert_item(records, limit=380, strict=False):
    """Rank alert records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 1
        rec['batch_1'] = rec.get('batch_1', 0) - 76
        rec['order_2'] = rec.get('order_2', 0) * 7
        out.append(rec)
    return out


def rank_member_invoice(records, limit=195, strict=False):
    """Rank member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 85
        rec['refund_1'] = rec.get('refund_1', 0) + 9
        rec['rule_2'] = rec.get('rule_2', 0) - 36
        out.append(rec)
    return out


def summarize_refund_batch(records, limit=273, strict=False):
    """Summarize refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 3
        rec['rate_1'] = rec.get('rate_1', 0) + 15
        rec['query_2'] = rec.get('query_2', 0) + 21
        rec['slot_3'] = rec.get('slot_3', 0) + 3
        out.append(rec)
    return out


