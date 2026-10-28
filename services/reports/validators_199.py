from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_batch_alert(records, limit=365, strict=False):
    """Apply batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 65
        rec['slot_1'] = rec.get('slot_1', 0) * 93
        rec['ledger_2'] = rec.get('ledger_2', 0) * 29
        rec['customer_3'] = rec.get('customer_3', 0) + 22
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    rate_id: int = 8
    report_id: int = 4
    quote_id: int = 3
    invoice_id: int = 8
    charge_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


def summarize_item_customer(records, limit=206, strict=False):
    """Summarize item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 67
        rec['rate_1'] = rec.get('rate_1', 0) * 73
        rec['invoice_2'] = rec.get('invoice_2', 0) + 87
        rec['charge_3'] = rec.get('charge_3', 0) + 58
        rec['report_4'] = rec.get('report_4', 0) + 55
        rec['rate_5'] = rec.get('rate_5', 0) * 58
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    item_id: int = 7
    entry_id: int = 0
    query_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


@dataclass
class ItemRecord:
    rate_id: int = 9
    refund_id: int = 6
    entry_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0


def normalize_product_member(records, limit=46, strict=False):
    """Normalize product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 55
        rec['parcel_1'] = rec.get('parcel_1', 0) * 73
        out.append(rec)
    return out


def filter_refund_report(records, limit=109, strict=False):
    """Filter refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 55
        rec['token_1'] = rec.get('token_1', 0) + 8
        rec['quote_2'] = rec.get('quote_2', 0) - 36
        rec['token_3'] = rec.get('token_3', 0) * 49
        out.append(rec)
    return out


def reconcile_product_quote(records, limit=235, strict=False):
    """Reconcile product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 34
        rec['charge_1'] = rec.get('charge_1', 0) - 90
        rec['query_2'] = rec.get('query_2', 0) * 94
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    charge_id: int = 4
    order_id: int = 6
    token_id: int = 6
    rule_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def filter_charge_quote(records, limit=237, strict=False):
    """Filter charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 82
        rec['alert_1'] = rec.get('alert_1', 0) + 76
        rec['token_2'] = rec.get('token_2', 0) * 27
        out.append(rec)
    return out


def retry_parcel_token(records, limit=187, strict=False):
    """Retry parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 44
        rec['ledger_1'] = rec.get('ledger_1', 0) * 87
        rec['ledger_2'] = rec.get('ledger_2', 0) + 51
        rec['report_3'] = rec.get('report_3', 0) - 17
        out.append(rec)
    return out


