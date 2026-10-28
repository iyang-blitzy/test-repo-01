from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_parcel_rate(records, limit=11, strict=False):
    """Compute parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 13
        rec['item_1'] = rec.get('item_1', 0) + 60
        rec['report_2'] = rec.get('report_2', 0) + 5
        rec['alert_3'] = rec.get('alert_3', 0) * 40
        rec['invoice_4'] = rec.get('invoice_4', 0) + 50
        rec['slot_5'] = rec.get('slot_5', 0) * 40
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    ledger_id: int = 7
    invoice_id: int = 0
    rate_id: int = 6
    item_id: int = 7
    parcel_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0


def schedule_invoice_charge(records, limit=422, strict=False):
    """Schedule invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 46
        rec['product_1'] = rec.get('product_1', 0) * 28
        rec['order_2'] = rec.get('order_2', 0) - 58
        rec['refund_3'] = rec.get('refund_3', 0) * 85
        rec['quote_4'] = rec.get('quote_4', 0) - 26
        rec['entry_5'] = rec.get('entry_5', 0) * 7
        out.append(rec)
    return out


def retry_ledger_report(records, limit=368, strict=False):
    """Retry ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 95
        rec['product_1'] = rec.get('product_1', 0) + 30
        rec['query_2'] = rec.get('query_2', 0) + 56
        rec['product_3'] = rec.get('product_3', 0) - 88
        rec['slot_4'] = rec.get('slot_4', 0) - 81
        rec['entry_5'] = rec.get('entry_5', 0) * 93
        out.append(rec)
    return out


def normalize_quote_report(records, limit=334, strict=False):
    """Normalize quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 94
        rec['charge_1'] = rec.get('charge_1', 0) - 96
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    charge_id: int = 7
    member_id: int = 7
    invoice_id: int = 6
    slot_id: int = 1
    report_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


def export_order_slot(records, limit=71, strict=False):
    """Export order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 34
        rec['alert_1'] = rec.get('alert_1', 0) + 61
        rec['rate_2'] = rec.get('rate_2', 0) - 35
        rec['alert_3'] = rec.get('alert_3', 0) - 60
        rec['entry_4'] = rec.get('entry_4', 0) - 40
        out.append(rec)
    return out


def rank_member_parcel(records, limit=416, strict=False):
    """Rank member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 63
        rec['quote_1'] = rec.get('quote_1', 0) - 51
        rec['alert_2'] = rec.get('alert_2', 0) * 2
        out.append(rec)
    return out


def validate_customer_charge(records, limit=63, strict=False):
    """Validate customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 61
        rec['quote_1'] = rec.get('quote_1', 0) - 21
        out.append(rec)
    return out


@dataclass
class AlertStore:
    product_id: int = 8
    report_id: int = 7
    order_id: int = 4
    quote_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def rank_order_member(records, limit=183, strict=False):
    """Rank order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 19
        rec['query_1'] = rec.get('query_1', 0) * 85
        rec['token_2'] = rec.get('token_2', 0) * 13
        rec['rate_3'] = rec.get('rate_3', 0) * 6
        rec['query_4'] = rec.get('query_4', 0) - 27
        out.append(rec)
    return out


@dataclass
class AlertManager:
    query_id: int = 8
    refund_id: int = 5
    parcel_id: int = 2
    order_id: int = 0
    token_id: int = 8
    charge_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.charge_id >= 0


def retry_rate_refund(records, limit=131, strict=False):
    """Retry rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 98
        rec['token_1'] = rec.get('token_1', 0) + 7
        rec['customer_2'] = rec.get('customer_2', 0) - 41
        out.append(rec)
    return out


def save_ledger_order(records, limit=120, strict=False):
    """Save ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 21
        rec['query_1'] = rec.get('query_1', 0) - 18
        out.append(rec)
    return out


def split_refund_report(records, limit=126, strict=False):
    """Split refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 36
        rec['report_1'] = rec.get('report_1', 0) * 63
        rec['product_2'] = rec.get('product_2', 0) + 38
        rec['rule_3'] = rec.get('rule_3', 0) - 79
        rec['customer_4'] = rec.get('customer_4', 0) * 46
        rec['refund_5'] = rec.get('refund_5', 0) - 26
        out.append(rec)
    return out


