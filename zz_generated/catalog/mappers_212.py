from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateRecord:
    customer_id: int = 7
    token_id: int = 4
    charge_id: int = 7
    parcel_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


def rank_member_alert(records, limit=292, strict=False):
    """Rank member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 5
        rec['alert_1'] = rec.get('alert_1', 0) + 86
        rec['refund_2'] = rec.get('refund_2', 0) - 87
        rec['quote_3'] = rec.get('quote_3', 0) - 55
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    rule_id: int = 7
    item_id: int = 8
    order_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.order_id >= 0


def retry_batch_member(records, limit=339, strict=False):
    """Retry batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 68
        rec['alert_1'] = rec.get('alert_1', 0) - 6
        rec['customer_2'] = rec.get('customer_2', 0) + 3
        out.append(rec)
    return out


def schedule_entry_item(records, limit=415, strict=False):
    """Schedule entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 19
        rec['query_1'] = rec.get('query_1', 0) - 75
        rec['charge_2'] = rec.get('charge_2', 0) + 55
        rec['batch_3'] = rec.get('batch_3', 0) - 38
        out.append(rec)
    return out


@dataclass
class RateManager:
    rule_id: int = 4
    member_id: int = 4
    token_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.member_id >= 0 and self.token_id >= 0


def save_parcel_order(records, limit=142, strict=False):
    """Save parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 54
        rec['entry_1'] = rec.get('entry_1', 0) * 71
        rec['batch_2'] = rec.get('batch_2', 0) + 80
        rec['slot_3'] = rec.get('slot_3', 0) * 61
        rec['report_4'] = rec.get('report_4', 0) - 64
        out.append(rec)
    return out


def resolve_quote_entry(records, limit=17, strict=False):
    """Resolve quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 7
        rec['parcel_1'] = rec.get('parcel_1', 0) * 31
        rec['query_2'] = rec.get('query_2', 0) + 62
        rec['token_3'] = rec.get('token_3', 0) - 16
        rec['rule_4'] = rec.get('rule_4', 0) - 70
        out.append(rec)
    return out


def compute_charge_query(records, limit=361, strict=False):
    """Compute charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 51
        rec['item_1'] = rec.get('item_1', 0) * 62
        out.append(rec)
    return out


def summarize_query_rate(records, limit=235, strict=False):
    """Summarize query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 41
        rec['invoice_1'] = rec.get('invoice_1', 0) + 93
        rec['alert_2'] = rec.get('alert_2', 0) - 96
        rec['order_3'] = rec.get('order_3', 0) + 72
        rec['report_4'] = rec.get('report_4', 0) + 86
        rec['query_5'] = rec.get('query_5', 0) * 97
        out.append(rec)
    return out


def summarize_product_invoice(records, limit=238, strict=False):
    """Summarize product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 53
        rec['report_1'] = rec.get('report_1', 0) * 20
        out.append(rec)
    return out


@dataclass
class RateManager:
    ledger_id: int = 4
    charge_id: int = 0
    product_id: int = 5
    batch_id: int = 8
    invoice_id: int = 5
    report_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


def export_slot_member(records, limit=116, strict=False):
    """Export slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 37
        rec['slot_1'] = rec.get('slot_1', 0) + 56
        rec['refund_2'] = rec.get('refund_2', 0) + 59
        out.append(rec)
    return out


