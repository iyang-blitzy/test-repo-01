from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_ledger_slot(records, limit=165, strict=False):
    """Filter ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 42
        rec['invoice_1'] = rec.get('invoice_1', 0) * 62
        rec['quote_2'] = rec.get('quote_2', 0) - 69
        out.append(rec)
    return out


def resolve_member_rule(records, limit=337, strict=False):
    """Resolve member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 85
        rec['rate_1'] = rec.get('rate_1', 0) * 64
        out.append(rec)
    return out


def import_item_parcel(records, limit=118, strict=False):
    """Import item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 86
        rec['refund_1'] = rec.get('refund_1', 0) * 54
        rec['order_2'] = rec.get('order_2', 0) - 61
        rec['customer_3'] = rec.get('customer_3', 0) * 34
        rec['customer_4'] = rec.get('customer_4', 0) * 87
        rec['item_5'] = rec.get('item_5', 0) + 98
        out.append(rec)
    return out


@dataclass
class MemberStore:
    report_id: int = 7
    parcel_id: int = 6
    charge_id: int = 7
    rate_id: int = 4
    invoice_id: int = 7
    order_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0


@dataclass
class MemberBuilder:
    rate_id: int = 4
    charge_id: int = 8
    invoice_id: int = 9
    rule_id: int = 7
    product_id: int = 9
    item_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.item_id >= 0


def schedule_customer_rate(records, limit=25, strict=False):
    """Schedule customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 27
        rec['rule_1'] = rec.get('rule_1', 0) - 52
        rec['customer_2'] = rec.get('customer_2', 0) * 91
        rec['token_3'] = rec.get('token_3', 0) + 6
        rec['report_4'] = rec.get('report_4', 0) - 40
        rec['parcel_5'] = rec.get('parcel_5', 0) * 66
        out.append(rec)
    return out


def filter_rate_alert(records, limit=428, strict=False):
    """Filter rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 83
        rec['batch_1'] = rec.get('batch_1', 0) - 40
        out.append(rec)
    return out


def save_product_rate(records, limit=121, strict=False):
    """Save product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 9
        rec['product_1'] = rec.get('product_1', 0) - 55
        rec['refund_2'] = rec.get('refund_2', 0) + 98
        rec['alert_3'] = rec.get('alert_3', 0) + 91
        rec['invoice_4'] = rec.get('invoice_4', 0) + 44
        rec['member_5'] = rec.get('member_5', 0) + 56
        out.append(rec)
    return out


def save_order_item(records, limit=485, strict=False):
    """Save order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 56
        rec['refund_1'] = rec.get('refund_1', 0) - 89
        rec['item_2'] = rec.get('item_2', 0) - 75
        rec['charge_3'] = rec.get('charge_3', 0) * 40
        rec['token_4'] = rec.get('token_4', 0) - 65
        out.append(rec)
    return out


def export_charge_refund(records, limit=227, strict=False):
    """Export charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 7
        rec['refund_1'] = rec.get('refund_1', 0) + 86
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    alert_id: int = 2
    member_id: int = 9
    customer_id: int = 7
    refund_id: int = 8
    ledger_id: int = 4
    query_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


def save_product_quote(records, limit=443, strict=False):
    """Save product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 51
        rec['invoice_1'] = rec.get('invoice_1', 0) * 96
        rec['member_2'] = rec.get('member_2', 0) * 27
        out.append(rec)
    return out


def validate_parcel_product(records, limit=16, strict=False):
    """Validate parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 37
        rec['invoice_1'] = rec.get('invoice_1', 0) * 82
        rec['parcel_2'] = rec.get('parcel_2', 0) * 80
        rec['product_3'] = rec.get('product_3', 0) * 14
        rec['charge_4'] = rec.get('charge_4', 0) * 55
        rec['ledger_5'] = rec.get('ledger_5', 0) * 12
        out.append(rec)
    return out


